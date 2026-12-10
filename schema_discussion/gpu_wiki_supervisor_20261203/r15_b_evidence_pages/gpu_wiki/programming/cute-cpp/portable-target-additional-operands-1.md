# PORTABLE · 预处理与工具链条件（1）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-849a919d1199cf7"></a> 该预处理段中的具名配置为 `CUTE_ARCH_MMA_SM90A_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM90A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L36)

<a id="operand-9d670ff659b5f6e"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM90_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM90_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L41)

<a id="operand-332248c10e288c3"></a> 该预处理段中的具名配置为 `CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L45)

<a id="operand-703936c634604ae"></a> 该预处理段中的具名配置为 `CUTE_ARCH_STSM_SM90_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM90_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L50)

<a id="operand-2e26a05cb242b47"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L56)

<a id="operand-20256ad880bd833"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_F16BF16_MMA_SCALED_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L73)

<a id="operand-d235d7aef454cd9"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_F16BF16_MMA_SCALED_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L89)

<a id="operand-a1b1bfaa7aca9da"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM120F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121F_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L93)

<a id="operand-b5977a2080162ae"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_S8_MMA_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM110A_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L120)

<a id="operand-2511df206984124"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_S8_MMA_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L124)

<a id="operand-403fbe4c794d5db"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L128)

<a id="operand-c2606abca22e605"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_TMEM_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L135)

<a id="operand-3331f152c2e11f6"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM100_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L140)

<a id="operand-b406826b65059a0"></a> 该预处理段中的具名配置为 `CUTE_ARCH_FFMA2_SM100_ENABLED, CUTE_ARCH_FLOAT2_MATH_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L146)

<a id="operand-54cb8948fe290a4"></a> 该预处理段中的具名配置为 `CUTE_ARCH_MMA_SM120_ENABLED, CUTE_ARCH_TMA_SM120_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM120_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM120A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L153)

<a id="operand-e4adee0b0a97834"></a> 该预处理段中的具名配置为 `CUTE_ARCH_MXF4NVF4_4X_UE8M0_MMA_ENABLED`。原行 `#  if (__CUDACC_VER_MAJOR__ == 13 && __CUDACC_VER_MINOR__ >= 1)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L167)

<a id="operand-dfb4c25093ce13d"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED, CUTE_ARCH_TCGEN05_TMEM_ENABLED, CUTE_ARCH_TMA_SM100_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM101F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L180)

<a id="operand-70310f6849ff90b"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM120F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121F_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L187)

<a id="operand-d0a1ca90b8ca493"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LOAD256_SM100A_ENABLED, CUTE_ARCH_STORE256_SM100A_ENABLED`。原行 `#  if (__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 9))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L197)

<a id="operand-438220f3731b74c"></a> 该预处理段中的具名配置为 `CUTE_ARCH_FLOAT2_MATH_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L204)

<a id="operand-40f5c87fb1ecd2a"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_MXF4NVF4_MMA_ULTRA_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM103_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L208)

<a id="operand-3102acff9555de5"></a> 该预处理段中的具名配置为 `CUTE_NVCC_SUPPORTS_CVTA_GENERIC_TO_SHARED`。原行 `#if __CUDACC_VER_MAJOR__ >= 11` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/util.hpp#L52)

<a id="operand-c0acad95dcfa81d"></a> 该预处理段中的具名配置为 `CUTE_NVCC_SUPPORTS_NVVM_GET_SMEM_POINTER`。原行 `#if __CUDACC_VER_MAJOR__ == 10 && __CUDACC_VER_MINOR__ >= 2` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/util.hpp#L57)

<a id="operand-076422b260ad4a5"></a> 该预处理段中的具名配置为 `CUTE_CVTA_GENERIC_TO_SHARED_SUPPORTED`。原行 `#if CUTE_NVCC_SUPPORTS_CVTA_GENERIC_TO_SHARED &#124;&#124; CUTE_CLANG_SUPPORTS_CVTA_GENERIC_TO_SHARED` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/util.hpp#L62)

<a id="operand-51590123d50be78"></a> 该预处理段中的具名配置为 `CUTE_CVTA_GENERIC_TO_SHARED_ACTIVATED`。原行 `#if !defined(CUTE_CVTA_GENERIC_TO_SHARED_ACTIVATED) && CUTE_CVTA_GENERIC_TO_SHARED_SUPPORTED && defined(__CUDA_ARCH__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/util.hpp#L66)

<a id="operand-2d2130dac5b3c6a"></a> 该预处理段中的具名配置为 `CUTE_NVVM_GET_SMEM_POINTER_SUPPORTED`。原行 `#if CUTE_NVCC_SUPPORTS_NVVM_GET_SMEM_POINTER &#124;&#124; CUTE_CLANG_SUPPORTS_NVVM_GET_SMEM_POINTER` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/util.hpp#L70)

<a id="operand-4da1aef00b048d5"></a> 该预处理段中的具名配置为 `CUTE_NVVM_GET_SMEM_POINTER_ACTIVATED`。原行 `#if !defined(CUTE_NVVM_GET_SMEM_POINTER_ACTIVATED) && CUTE_NVVM_GET_SMEM_POINTER_SUPPORTED && defined(__CUDA_ARCH__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/util.hpp#L74)

<a id="operand-7ab3f2e1659d5b2"></a> 该预处理段中的具名配置为 `CUTE_ARCH_MMA_SM90A_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM90A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L36)

<a id="operand-fe98fb385c4db76"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM90_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM90_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L41)

<a id="operand-da69434505d1256"></a> 该预处理段中的具名配置为 `CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L45)

<a id="operand-8a62f0413951b38"></a> 该预处理段中的具名配置为 `CUTE_ARCH_STSM_SM90_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM90_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L50)

<a id="operand-90fe72c8c7288c0"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L56)

<a id="operand-c0b199260210948"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_F16BF16_MMA_SCALED_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L73)

<a id="operand-cfeb356f3c5b0a1"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_F16BF16_MMA_SCALED_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L89)

<a id="operand-119895cd65ee2a0"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM120F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121F_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L93)

<a id="operand-55934dcdf79a184"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_S8_MMA_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM110A_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L120)

<a id="operand-057459134ed3405"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_S8_MMA_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L124)

<a id="operand-b132ac06b78f0d2"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L128)

<a id="operand-c83c680d89ee546"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_TMEM_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L135)

<a id="operand-3029460d037be55"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM100_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L140)

<a id="operand-17994c47f884c28"></a> 该预处理段中的具名配置为 `CUTE_ARCH_FFMA2_SM100_ENABLED, CUTE_ARCH_FLOAT2_MATH_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L146)

<a id="operand-2adcd889bb285a5"></a> 该预处理段中的具名配置为 `CUTE_ARCH_MMA_SM120_ENABLED, CUTE_ARCH_TMA_SM120_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM120_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM120A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L153)

<a id="operand-cb52a1d76795a63"></a> 该预处理段中的具名配置为 `CUTE_ARCH_MXF4NVF4_4X_UE8M0_MMA_ENABLED`。原行 `#  if (__CUDACC_VER_MAJOR__ == 13 && __CUDACC_VER_MINOR__ >= 1)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L167)

<a id="operand-a1e320bf4dc8371"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED, CUTE_ARCH_TCGEN05_TMEM_ENABLED, CUTE_ARCH_TMA_SM100_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM101F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L180)

<a id="operand-38f75b0c0f26f74"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM120F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121F_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L187)

<a id="operand-5bc63d0146ca735"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LOAD256_SM100A_ENABLED, CUTE_ARCH_STORE256_SM100A_ENABLED`。原行 `#  if (__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 9))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L197)

<a id="operand-5b2224e41be55fb"></a> 该预处理段中的具名配置为 `CUTE_ARCH_FLOAT2_MATH_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L204)

<a id="operand-fd1d4b63885c975"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_MXF4NVF4_MMA_ULTRA_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM103_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L208)

<a id="operand-b58300d52296b2b"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_TMEM_STAT_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L212)

<a id="operand-6938f5b3b92bff2"></a> 该预处理段中的具名配置为 `CUTE_ARCH_MMA_SM90A_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM90A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L36)

<a id="operand-3fcb7c36733ecee"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM90_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM90_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L41)

<a id="operand-8f7b07bdd4f910c"></a> 该预处理段中的具名配置为 `CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L45)

<a id="operand-d9fab94bc7626eb"></a> 该预处理段中的具名配置为 `CUTE_ARCH_STSM_SM90_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM90_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L50)

<a id="operand-86627ecaa14b2d8"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L56)

<a id="operand-13f8d19454a2c27"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_F16BF16_MMA_SCALED_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L73)

<a id="operand-287e63a4c150297"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_F16BF16_MMA_SCALED_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L89)

<a id="operand-4f5cd4e094672f9"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM120F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121F_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L93)

<a id="operand-cfc6a860a73e1bb"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_S8_MMA_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM110A_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L120)

<a id="operand-500e2191068a48f"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_S8_MMA_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L124)

<a id="operand-7d12bc0502c87bd"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L128)

<a id="operand-4f74fd841fbcab6"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_TMEM_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L135)

<a id="operand-a976a57a7675df1"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM100_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L140)

<a id="operand-5bcc40d778bccee"></a> 该预处理段中的具名配置为 `CUTE_ARCH_FFMA2_SM100_ENABLED, CUTE_ARCH_FLOAT2_MATH_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L146)

<a id="operand-8d409f8d8887b85"></a> 该预处理段中的具名配置为 `CUTE_ARCH_MMA_SM120_ENABLED, CUTE_ARCH_TMA_SM120_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM120_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM120A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L153)

<a id="operand-78b43cc5dc66d3b"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED, CUTE_ARCH_TCGEN05_TMEM_ENABLED, CUTE_ARCH_TMA_SM100_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM101F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L177)

<a id="operand-e93e1fdb2a598e4"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM120F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121F_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L184)

<a id="operand-0b57c6515b0d040"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LOAD256_SM100A_ENABLED, CUTE_ARCH_STORE256_SM100A_ENABLED`。原行 `#  if (__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 9))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L194)

<a id="operand-e56ecd0a912c403"></a> 该预处理段中的具名配置为 `CUTE_ARCH_FLOAT2_MATH_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L201)

<a id="operand-49f7dc29e026d57"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_MXF4NVF4_MMA_ULTRA_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM103_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/config.hpp#L205)

<a id="operand-6f34ae708f9afc7"></a> 该预处理段中的具名配置为 `CUTE_ARCH_MMA_SM90A_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM90A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L36)

<a id="operand-96e1def7a84574c"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM90_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM90_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L41)

<a id="operand-ce012c4abb23307"></a> 该预处理段中的具名配置为 `CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L45)

<a id="operand-6faf7f304a0b1d7"></a> 该预处理段中的具名配置为 `CUTE_ARCH_STSM_SM90_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM90_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L50)

<a id="operand-d8b1db08020255c"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L56)

<a id="operand-dc8dfda4e1488e0"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_F16BF16_MMA_SCALED_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L73)

<a id="operand-3b5d793c3f50f1d"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_F16BF16_MMA_SCALED_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L89)

<a id="operand-9cab5cef37dead9"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM120F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121F_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L93)

<a id="operand-c5ce73870e2da86"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_S8_MMA_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM110A_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L120)

<a id="operand-be650c4214b1c80"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_S8_MMA_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L124)

<a id="operand-601a6fc4f37fdb0"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L128)

<a id="operand-887b1b9c0687abe"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_TMEM_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L135)

<a id="operand-c7c6a954220e311"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM100_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L140)

<a id="operand-1e033b431d47c60"></a> 该预处理段中的具名配置为 `CUTE_ARCH_FFMA2_SM100_ENABLED, CUTE_ARCH_FLOAT2_MATH_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L146)

<a id="operand-bad0daeff0a4550"></a> 该预处理段中的具名配置为 `CUTE_ARCH_MMA_SM120_ENABLED, CUTE_ARCH_TMA_SM120_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM120_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM120A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L153)

<a id="operand-81959274860ae68"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED, CUTE_ARCH_TCGEN05_TMEM_ENABLED, CUTE_ARCH_TMA_SM100_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM101F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L185)

<a id="operand-68966124e9c3ab4"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM120F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121F_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L192)

<a id="operand-fd09ed7951243a1"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LOAD256_SM100A_ENABLED, CUTE_ARCH_STORE256_SM100A_ENABLED`。原行 `#  if (__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 9))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L202)

<a id="operand-32b7f05705414ba"></a> 该预处理段中的具名配置为 `CUTE_ARCH_FLOAT2_MATH_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L209)

<a id="operand-640ab0b504ed08f"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_MXF4NVF4_MMA_ULTRA_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM103_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/config.hpp#L213)

<a id="operand-df68351440e6230"></a> 该预处理段中的具名配置为 `CUTE_ARCH_MMA_SM90A_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM90A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L36)

<a id="operand-8568ac2f79861c9"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM90_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM90_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L41)

<a id="operand-911f9e01b94296d"></a> 该预处理段中的具名配置为 `CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L45)

<a id="operand-cf4a54d8b0b3485"></a> 该预处理段中的具名配置为 `CUTE_ARCH_STSM_SM90_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM90_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L50)

<a id="operand-808ec987c87f9d3"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L56)

<a id="operand-0e92eed6fcae8c7"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_F16BF16_MMA_SCALED_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L73)

<a id="operand-cd003beea417285"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_F16BF16_MMA_SCALED_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L89)

<a id="operand-f32e3deebef663d"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM120F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121F_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L93)

<a id="operand-d023b2e2cfee01a"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_S8_MMA_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM110A_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L120)

<a id="operand-6ae06d0760f3841"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_S8_MMA_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L124)

<a id="operand-0774d1c378996cf"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L128)

<a id="operand-c75679f7801cb41"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_TMEM_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L135)

<a id="operand-8e5eeec551730d8"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM100_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM101A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L140)

<a id="operand-8159c413a9b9524"></a> 该预处理段中的具名配置为 `CUTE_ARCH_FFMA2_SM100_ENABLED, CUTE_ARCH_FLOAT2_MATH_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100A_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L146)

<a id="operand-e7cbba13be7c529"></a> 该预处理段中的具名配置为 `CUTE_ARCH_MMA_SM120_ENABLED, CUTE_ARCH_TMA_SM120_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM120_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM120A_ENABLED) &#124;&#124;\` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L153)

<a id="operand-a26e399fb6dad0e"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED, CUTE_ARCH_TCGEN05_TMEM_ENABLED, CUTE_ARCH_TMA_SM100_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM101F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L177)

<a id="operand-42203216a2d27fd"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED`。原行 `#if (defined(CUTLASS_ARCH_MMA_SM120F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121F_ENABLED))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L184)

<a id="operand-926efac2cdfd8f2"></a> 该预处理段中的具名配置为 `CUTE_ARCH_LOAD256_SM100A_ENABLED, CUTE_ARCH_STORE256_SM100A_ENABLED`。原行 `#  if (__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 9))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L194)

<a id="operand-e671d28f68d4762"></a> 该预处理段中的具名配置为 `CUTE_ARCH_FLOAT2_MATH_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L201)

<a id="operand-9c1be0161de75a0"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TCGEN05_MXF4NVF4_MMA_ULTRA_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM103_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/config.hpp#L205)

<a id="operand-2bfde7a1d9053ae"></a> 该预处理段中的具名配置为 `CUTE_ARCH_TMA_SM90_ENABLED`。原行 `#if defined(CUTLASS_ARCH_MMA_SM90_ENABLED)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/config.hpp#L36)

[返回PORTABLE 专题](../cuda-cpp/target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](../cuda-cpp/target-selection-target-evidence-guide.md#category-48e870b2a)
