# PORTABLE · 预处理与工具链条件（2）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-18bb079b5624834"></a> 该预处理段中的具名配置为 `CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/config.hpp#L40)

<a id="operand-19c5403edef566c"></a> 该预处理段中的具名配置为 `CUTE_ARCH_STSM_SM90_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM90_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/config.hpp#L45)

<a id="operand-14a1047def917d6"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/config.hpp#L52)

<a id="operand-70f9ff8be80fdf7"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_S8_MMA_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/config.hpp#L67)

<a id="operand-9a411a5bb350418"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/config.hpp#L71)

<a id="operand-9528795fd9a8ea0"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_TMEM_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/config.hpp#L76)

<a id="operand-b67dbea00b0fc52"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM100_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/config.hpp#L80)

<a id="operand-5706dc2fab91c13"></a> 该预处理段中的具名配置为 `CUTE_ARCH_FLOAT2_MATH_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/config.hpp#L85)

<a id="operand-aaef70cfce4ecb8"></a> 该预处理段中的具名配置为 `CUTE_NVCC_SUPPORTS_CVTA_GENERIC_TO_SHARED`。原行 `#if __CUDACC_VER_MAJOR__ >= 11` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/util.hpp#L51)

<a id="operand-d838ee03be4d77c"></a> 该预处理段中的具名配置为 `CUTE_NVCC_SUPPORTS_NVVM_GET_SMEM_POINTER`。原行 `#if __CUDACC_VER_MAJOR__ == 10 && __CUDACC_VER_MINOR__ >= 2` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/util.hpp#L56)

<a id="operand-73b4af877bf5d05"></a> 该预处理段中的具名配置为 `CUTE_CVTA_GENERIC_TO_SHARED_SUPPORTED`。原行 `#if CUTE_NVCC_SUPPORTS_CVTA_GENERIC_TO_SHARED &#124;&#124; CUTE_CLANG_SUPPORTS_CVTA_GENERIC_TO_SHARED` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/util.hpp#L61)

<a id="operand-a382b370b32b305"></a> 该预处理段中的具名配置为 `CUTE_CVTA_GENERIC_TO_SHARED_ACTIVATED`。原行 `#if !defined(CUTE_CVTA_GENERIC_TO_SHARED_ACTIVATED) && CUTE_CVTA_GENERIC_TO_SHARED_SUPPORTED && defined(__CUDA_ARCH__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/util.hpp#L65)

<a id="operand-5f1e7f5b004f805"></a> 该预处理段中的具名配置为 `CUTE_NVVM_GET_SMEM_POINTER_SUPPORTED`。原行 `#if CUTE_NVCC_SUPPORTS_NVVM_GET_SMEM_POINTER &#124;&#124; CUTE_CLANG_SUPPORTS_NVVM_GET_SMEM_POINTER` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/util.hpp#L69)

<a id="operand-e5550b4f8c05352"></a> 该预处理段中的具名配置为 `CUTE_NVVM_GET_SMEM_POINTER_ACTIVATED`。原行 `#if !defined(CUTE_NVVM_GET_SMEM_POINTER_ACTIVATED) && CUTE_NVVM_GET_SMEM_POINTER_SUPPORTED && defined(__CUDA_ARCH__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/util.hpp#L73)

<a id="operand-704d0faa3c02a63"></a> 该预处理段中的具名配置为 `CUTE_NVCC_SUPPORTS_CVTA_GENERIC_TO_SHARED`。原行 `#if __CUDACC_VER_MAJOR__ >= 11` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/util.hpp#L51)

<a id="operand-ed4d5e48dba5b9b"></a> 该预处理段中的具名配置为 `CUTE_NVCC_SUPPORTS_NVVM_GET_SMEM_POINTER`。原行 `#if __CUDACC_VER_MAJOR__ == 10 && __CUDACC_VER_MINOR__ >= 2` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/util.hpp#L56)

<a id="operand-546f66934e5829b"></a> 该预处理段中的具名配置为 `CUTE_CVTA_GENERIC_TO_SHARED_SUPPORTED`。原行 `#if CUTE_NVCC_SUPPORTS_CVTA_GENERIC_TO_SHARED &#124;&#124; CUTE_CLANG_SUPPORTS_CVTA_GENERIC_TO_SHARED` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/util.hpp#L61)

<a id="operand-5095626eefe574f"></a> 该预处理段中的具名配置为 `CUTE_CVTA_GENERIC_TO_SHARED_ACTIVATED`。原行 `#if !defined(CUTE_CVTA_GENERIC_TO_SHARED_ACTIVATED) && CUTE_CVTA_GENERIC_TO_SHARED_SUPPORTED && defined(__CUDA_ARCH__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/util.hpp#L65)

<a id="operand-3a7d601939e181f"></a> 该预处理段中的具名配置为 `CUTE_NVVM_GET_SMEM_POINTER_SUPPORTED`。原行 `#if CUTE_NVCC_SUPPORTS_NVVM_GET_SMEM_POINTER &#124;&#124; CUTE_CLANG_SUPPORTS_NVVM_GET_SMEM_POINTER` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/util.hpp#L69)

<a id="operand-615223f8ec820cd"></a> 该预处理段中的具名配置为 `CUTE_NVVM_GET_SMEM_POINTER_ACTIVATED`。原行 `#if !defined(CUTE_NVVM_GET_SMEM_POINTER_ACTIVATED) && CUTE_NVVM_GET_SMEM_POINTER_SUPPORTED && defined(__CUDA_ARCH__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/util.hpp#L73)

<a id="operand-79fc711f9a617b8"></a> 该预处理段中的具名配置为 `CUTE_NVCC_SUPPORTS_CVTA_GENERIC_TO_SHARED`。原行 `#if __CUDACC_VER_MAJOR__ >= 11` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/util.hpp#L51)

<a id="operand-cbb79f747177674"></a> 该预处理段中的具名配置为 `CUTE_NVCC_SUPPORTS_NVVM_GET_SMEM_POINTER`。原行 `#if __CUDACC_VER_MAJOR__ == 10 && __CUDACC_VER_MINOR__ >= 2` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/util.hpp#L56)

<a id="operand-a1ea083827123d7"></a> 该预处理段中的具名配置为 `CUTE_CVTA_GENERIC_TO_SHARED_SUPPORTED`。原行 `#if CUTE_NVCC_SUPPORTS_CVTA_GENERIC_TO_SHARED &#124;&#124; CUTE_CLANG_SUPPORTS_CVTA_GENERIC_TO_SHARED` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/util.hpp#L61)

<a id="operand-c21c1aeec3e9900"></a> 该预处理段中的具名配置为 `CUTE_CVTA_GENERIC_TO_SHARED_ACTIVATED`。原行 `#if !defined(CUTE_CVTA_GENERIC_TO_SHARED_ACTIVATED) && CUTE_CVTA_GENERIC_TO_SHARED_SUPPORTED && defined(__CUDA_ARCH__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/util.hpp#L65)

<a id="operand-5eded6f69b35430"></a> 该预处理段中的具名配置为 `CUTE_NVVM_GET_SMEM_POINTER_SUPPORTED`。原行 `#if CUTE_NVCC_SUPPORTS_NVVM_GET_SMEM_POINTER &#124;&#124; CUTE_CLANG_SUPPORTS_NVVM_GET_SMEM_POINTER` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/util.hpp#L69)

<a id="operand-190b6cdb7e67d9b"></a> 该预处理段中的具名配置为 `CUTE_NVVM_GET_SMEM_POINTER_ACTIVATED`。原行 `#if !defined(CUTE_NVVM_GET_SMEM_POINTER_ACTIVATED) && CUTE_NVVM_GET_SMEM_POINTER_SUPPORTED && defined(__CUDA_ARCH__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/util.hpp#L73)

[返回PORTABLE 专题](../cuda-cpp/target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](../cuda-cpp/target-selection-target-evidence-guide.md#category-48e870b2a)
