# PORTABLE · 预处理与工具链条件（1）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-8ef305b600fada1"></a> 该预处理段中的具名配置为 `CUTLASS_HOST_DEVICE, CUTLASS_DEVICE`。原行 `#if defined(__NVCC__) &#124;&#124; (defined(__clang__) && defined(__CUDA__))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/detail/helper_macros.hpp#L49)

<a id="operand-99f45162c40d22b"></a> 该预处理段中的具名配置为 `CUTLASS_CONV_UNIT_TEST_RIGOROUS_SIZE_ENABLED`。原行 `#ifndef CUTLASS_CONV_UNIT_TEST_RIGOROUS_SIZE_ENABLED` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/detail/helper_macros.hpp#L103)

<a id="operand-f3aef36bfb2dde7"></a> 该预处理段中的具名配置为 `CUTLASS_ENABLE_TENSOR_CORE_MMA`。原行 `#if !defined(CUTLASS_ENABLE_TENSOR_CORE_MMA)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/detail/helper_macros.hpp#L109)

<a id="operand-0ef563c0dce4452"></a> 该预处理段中的具名配置为 `CUTLASS_GEMM_LOOP`。原行 `#if defined(__CUDA_ARCH__) && !defined(__INTELLISENSE__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/detail/helper_macros.hpp#L120)

<a id="operand-63b3608d26f9179"></a> 该预处理段中的具名配置为 `CUTLASS_PRAGMA_UNROLL, CUTLASS_PRAGMA_NO_UNROLL`。原行 `#if defined(__CUDACC_RTC__) &#124;&#124; (defined(__clang__) && defined(__CUDA__))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/detail/helper_macros.hpp#L121)

<a id="operand-224e7a88af8a634"></a> 该预处理段中的具名配置为 `CUTLASS_THREAD_LOCAL`。原行 `#if !defined(__CUDACC_RTC__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/detail/helper_macros.hpp#L141)

<a id="operand-82f13127d0f8e95"></a> 该预处理段中的具名配置为 `CUTLASS_DEBUG_TRACE_LEVEL`。原行 `#ifndef CUTLASS_DEBUG_TRACE_LEVEL` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/trace.h#L42)

<a id="operand-2545242a96bd8e0"></a> 该预处理段中的具名配置为 `CUTLASS_TRACE_HOST`。原行 `#if defined(__CUDA_ARCH__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/trace.h#L49)

<a id="operand-d5380e9fd41d5e8"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `CLANG` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/extended_types.h#L24)

<a id="operand-a44643aee275c1a"></a> 该预处理段中的具名配置为 `CUTLASS_GDC_ENABLED`。原行 `#if (defined(CUTLASS_ENABLE_GDC_FOR_SM90) && __CUDACC_VER_MAJOR__ >= 12 && \` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/grid_dependency_control.h#L30)

<a id="operand-9549d8fa2b02233"></a> 该预处理段中的具名配置为 `CUTLASS_GDC_ENABLED`。原行 `#if (CUDA_BARRIER_ENABLED && defined(CUTLASS_ENABLE_GDC_FOR_SM100) && defined(__CUDA_ARCH__) && \` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/grid_dependency_control.h#L37)

<a id="operand-e2a08f6a1ea966e"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/uninitialized_copy.cuh#L25)

<a id="operand-25e0d23b2bf3dd9"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVCC, ==, 12, 0` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L63)

<a id="operand-01e0e56c8219fcf"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVCC, ==, 12, 0` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L78)

<a id="operand-e1dcfd7136eefef"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVCC, ==, 12, 0` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_if.cu#L52)

<a id="operand-05472344c71e10c"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVCC, ==, 12, 0` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_if.cu#L67)

<a id="operand-f2e8cb55c0766db"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVCC, ==, 12, 0` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_flagged.cu#L60)

<a id="operand-56f1b388d7e85a6"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVCC, ==, 12, 0` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_flagged.cu#L75)

<a id="operand-47c66b37d48fd78"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVCC, ==, 12, 0` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_flagged_if.cu#L105)

<a id="operand-7d93bb294bc557f"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVCC, ==, 12, 0` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_flagged_if.cu#L120)

<a id="operand-a929c3e8d7d8177"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVCC, ==, 12, 0` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_if.cu#L63)

<a id="operand-72e7df80d602756"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVCC, ==, 12, 0` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_if.cu#L78)

<a id="operand-7a02bd5b0e766a9"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/epilogue.cuh#L19)

<a id="operand-8cbe0a2a857a273"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/prologue.cuh#L33)

<a id="operand-9d0d85bf5b4ebe2"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/prologue.cuh#L40)

<a id="operand-c5284cc661eaeca"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/thread.cuh#L26)

<a id="operand-2d57dcff50cde6c"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/thread.cuh#L37)

<a id="operand-83e2a998e524ec6"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/thread.cuh#L39)

<a id="operand-30e5a138be14c10"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVCC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/visit.cuh#L47)

<a id="operand-0fb8b0dafeb7b68"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/cuda_attributes.cuh#L23)

<a id="operand-5b902aab3ac4647"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/cuda_attributes.cuh#L23)

<a id="operand-f3acd39c0bfbb6b"></a> 该预处理段中的具名配置为 `CUDASTF_NO_DEVICE_STACK`。原行 `#if _CCCL_CUDA_COMPILATION() && !_CCCL_CUDA_COMPILER(NVHPC)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/cuda_attributes.cuh#L23)

<a id="operand-b2a1aee5c3ebd8a"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/cuda_attributes.cuh#L25)

<a id="operand-b4e34b6de6a41c1"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/cuda_attributes.cuh#L25)

<a id="operand-59e978f44746a58"></a> 该预处理段中的具名配置为 `__CUDAX_VERSION__, CUDAX_VERSION, CUDAX_VERSION_MAJOR, CUDAX_VERSION_MINOR, CUDAX_VERSION_PATCH`。原行 `#ifndef __CUDAX_VERSION__` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/version.cuh#L11)

<a id="operand-c3e64e4cc5e6759"></a> 该预处理段中的具名配置为 `CUDASTF_BOUNDSCHECK`。原行 `#  ifndef CUDASTF_BOUNDSCHECK` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/error_checks/slice_check_bounds.cu#L21)

<a id="operand-12762f275d3a0d8"></a> 该预处理段中的具名配置为 `CUTLASS_HOST_DEVICE_NOINLINE, CUTLASS_DEVICE_NOINLINE`。原行 `#if defined(__NVCC__) &#124;&#124; (defined(__clang__) and defined(__CUDA__))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/common/compile.cuh#L9)

<a id="operand-1c10dfa964a6d26"></a> 该预处理段中的具名配置为 `CUTLASS_GDC_ENABLED`。原行 `#if (defined(CUTLASS_ENABLE_GDC_FOR_SM90) && \` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/grid_dependency_control.h#L44)

<a id="operand-81f940743eaa13f"></a> 该预处理段中的具名配置为 `CUTLASS_GDC_ENABLED`。原行 `#if (CUDA_BARRIER_ENABLED && \` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/grid_dependency_control.h#L44)

<a id="operand-f7f728af172a276"></a> 该预处理段中的具名配置为 `CUTLASS_GDC_ENABLED`。原行 `#if (defined(CUTLASS_ENABLE_GDC_FOR_SM100) && \` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/grid_dependency_control.h#L50)

<a id="operand-c5363d824696e56"></a> 该预处理段中的具名配置为 `CUTLASS_GDC_ENABLED`。原行 `#if(CUDA_BARRIER_ENABLED && \` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/grid_dependency_control.h#L58)

<a id="operand-4bf12040c68a996"></a> 该预处理段中的具名配置为 `CUTLASS_GDC_ENABLED`。原行 `#if (CUDA_BARRIER_ENABLED && \` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/grid_dependency_control.h#L44)

<a id="operand-4b2ef88c29a486e"></a> 该预处理段中的具名配置为 `CUTLASS_GDC_ENABLED`。原行 `#if (defined(CUTLASS_ENABLE_GDC_FOR_SM100) && \` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/grid_dependency_control.h#L50)

<a id="operand-5d5de3901af0514"></a> 该预处理段中的具名配置为 `CUTLASS_GDC_ENABLED`。原行 `#if(CUDA_BARRIER_ENABLED && \` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/grid_dependency_control.h#L58)

<a id="operand-426af4b8b225042"></a> 该预处理段中的具名配置为 `CUTLASS_GDC_ENABLED`。原行 `#if (CUDA_BARRIER_ENABLED && \` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/grid_dependency_control.h#L44)

<a id="operand-d9947aa20d3fc32"></a> 该预处理段中的具名配置为 `CUTLASS_GDC_ENABLED`。原行 `#if (defined(CUTLASS_ENABLE_GDC_FOR_SM100) && \` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/grid_dependency_control.h#L50)

<a id="operand-1aa8ed90d8ab635"></a> 该预处理段中的具名配置为 `CUTLASS_GDC_ENABLED`。原行 `#if(CUDA_BARRIER_ENABLED && \` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/grid_dependency_control.h#L58)

<a id="operand-6cab27a6f6a60f8"></a> 该预处理段中的具名配置为 `CUTLASS_HOST_DEVICE, CUTLASS_DEVICE`。原行 `#if defined(__NVCC__) &#124;&#124; (defined(__clang__) && defined(__CUDA__))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/helper_macros.hpp#L49)

<a id="operand-101112cb78ae7cd"></a> 该预处理段中的具名配置为 `CUTLASS_CMATH_NAMESPACE`。原行 `#if defined(__CUDA_ARCH__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/helper_macros.hpp#L136)

<a id="operand-6fc00a9b0cb04d3"></a> 该预处理段中的具名配置为 `CUTLASS_CONV_UNIT_TEST_RIGOROUS_SIZE_ENABLED`。原行 `#ifndef CUTLASS_CONV_UNIT_TEST_RIGOROUS_SIZE_ENABLED` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/helper_macros.hpp#L147)

<a id="operand-72f9fb580b97a38"></a> 该预处理段中的具名配置为 `CUTLASS_ENABLE_TENSOR_CORE_MMA`。原行 `#if !defined(CUTLASS_ENABLE_TENSOR_CORE_MMA)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/helper_macros.hpp#L153)

<a id="operand-0df282a6c851198"></a> 该预处理段中的具名配置为 `CUTLASS_GEMM_LOOP`。原行 `#if defined(__CUDA_ARCH__) && !defined(__INTELLISENSE__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/helper_macros.hpp#L164)

<a id="operand-5e8d085d1911f27"></a> 该预处理段中的具名配置为 `CUTLASS_PRAGMA_UNROLL, CUTLASS_PRAGMA_NO_UNROLL`。原行 `#if defined(__CUDACC_RTC__) &#124;&#124; (defined(__clang__) && defined(__CUDA__))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/helper_macros.hpp#L165)

<a id="operand-3cff2a01f0a20a7"></a> 该预处理段中的具名配置为 `CUTLASS_THREAD_LOCAL`。原行 `#if !defined(__CUDACC_RTC__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/helper_macros.hpp#L185)

<a id="operand-eb2e60b622eab4e"></a> 该预处理段中的具名配置为 `CUTLASS_CONSTEXPR_IF_CXX17, CUTLASS_CXX17_OR_LATER`。原行 `#if (201700L <= CUTLASS_CPLUSPLUS)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/helper_macros.hpp#L199)

<a id="operand-acbfabb39ccaec8"></a> 该预处理段中的具名配置为 `CUTLASS_HOST_DEVICE, CUTLASS_DEVICE`。原行 `#if defined(__NVCC__) &#124;&#124; (defined(__clang__) && defined(__CUDA__))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/helper_macros.hpp#L49)

<a id="operand-5beba23405b4559"></a> 该预处理段中的具名配置为 `CUTLASS_CMATH_NAMESPACE`。原行 `#if defined(__CUDA_ARCH__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/helper_macros.hpp#L136)

<a id="operand-5ae440ba877ce4a"></a> 该预处理段中的具名配置为 `CUTLASS_CONV_UNIT_TEST_RIGOROUS_SIZE_ENABLED`。原行 `#ifndef CUTLASS_CONV_UNIT_TEST_RIGOROUS_SIZE_ENABLED` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/helper_macros.hpp#L147)

<a id="operand-070c4a7b095506d"></a> 该预处理段中的具名配置为 `CUTLASS_ENABLE_TENSOR_CORE_MMA`。原行 `#if !defined(CUTLASS_ENABLE_TENSOR_CORE_MMA)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/helper_macros.hpp#L153)

<a id="operand-fb3f428e3b69e25"></a> 该预处理段中的具名配置为 `CUTLASS_GEMM_LOOP`。原行 `#if defined(__CUDA_ARCH__) && !defined(__INTELLISENSE__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/helper_macros.hpp#L164)

<a id="operand-7bb2e0e47284dbf"></a> 该预处理段中的具名配置为 `CUTLASS_PRAGMA_UNROLL, CUTLASS_PRAGMA_NO_UNROLL`。原行 `#if defined(__CUDACC_RTC__) &#124;&#124; (defined(__clang__) && defined(__CUDA__))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/helper_macros.hpp#L165)

<a id="operand-ec947120cecf143"></a> 该预处理段中的具名配置为 `CUTLASS_THREAD_LOCAL`。原行 `#if !defined(__CUDACC_RTC__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/helper_macros.hpp#L185)

<a id="operand-f1742ea9f342976"></a> 该预处理段中的具名配置为 `CUTLASS_CONSTEXPR_IF_CXX17, CUTLASS_CXX17_OR_LATER`。原行 `#if (201703L <= CUTLASS_CPLUSPLUS)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/helper_macros.hpp#L201)

<a id="operand-e95d36a3b475be2"></a> 该预处理段中的具名配置为 `CUDA_ARCH_CONDITIONAL`。原行 `#if defined(__CUDA_ARCH_SPECIFIC__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/helper_macros.hpp#L214)

<a id="operand-b4d41c95bf0e417"></a> 该预处理段中的具名配置为 `CUDA_ARCH_FAMILY`。原行 `#if defined(__CUDA_ARCH_FAMILY_SPECIFIC__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/helper_macros.hpp#L225)

<a id="operand-2560aeae45bed72"></a> 该预处理段中的具名配置为 `CUDA_ARCH_CONDITIONAL_OR_FAMILY`。原行 `#if !defined(CUDA_ARCH_CONDITIONAL_OR_FAMILY)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/helper_macros.hpp#L233)

<a id="operand-db55a022e8441b3"></a> 该预处理段中的具名配置为 `CUTLASS_HOST_DEVICE, CUTLASS_DEVICE`。原行 `#if defined(__NVCC__) &#124;&#124; (defined(__clang__) && defined(__CUDA__))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/helper_macros.hpp#L49)

<a id="operand-41204c9458a679e"></a> 该预处理段中的具名配置为 `CUTLASS_CMATH_NAMESPACE`。原行 `#if defined(__CUDA_ARCH__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/helper_macros.hpp#L136)

<a id="operand-813931a5f5e20ba"></a> 该预处理段中的具名配置为 `CUTLASS_CONV_UNIT_TEST_RIGOROUS_SIZE_ENABLED`。原行 `#ifndef CUTLASS_CONV_UNIT_TEST_RIGOROUS_SIZE_ENABLED` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/helper_macros.hpp#L147)

<a id="operand-63c880227dd7822"></a> 该预处理段中的具名配置为 `CUTLASS_ENABLE_TENSOR_CORE_MMA`。原行 `#if !defined(CUTLASS_ENABLE_TENSOR_CORE_MMA)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/helper_macros.hpp#L153)

<a id="operand-c2e64cab4edb4fe"></a> 该预处理段中的具名配置为 `CUTLASS_GEMM_LOOP`。原行 `#if defined(__CUDA_ARCH__) && !defined(__INTELLISENSE__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/helper_macros.hpp#L164)

<a id="operand-44a9d38a1fa585c"></a> 该预处理段中的具名配置为 `CUTLASS_PRAGMA_UNROLL, CUTLASS_PRAGMA_NO_UNROLL`。原行 `#if defined(__CUDACC_RTC__) &#124;&#124; (defined(__clang__) && defined(__CUDA__))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/helper_macros.hpp#L165)

<a id="operand-a589121494f8af7"></a> 该预处理段中的具名配置为 `CUTLASS_THREAD_LOCAL`。原行 `#if !defined(__CUDACC_RTC__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/helper_macros.hpp#L185)

<a id="operand-9ae718994b47de7"></a> 该预处理段中的具名配置为 `CUTLASS_CONSTEXPR_IF_CXX17, CUTLASS_CXX17_OR_LATER`。原行 `#if (201703L <= CUTLASS_CPLUSPLUS)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/helper_macros.hpp#L201)

<a id="operand-8f076750fffae67"></a> 该预处理段中的具名配置为 `CUDA_ARCH_CONDITIONAL`。原行 `#if defined(__CUDA_ARCH_SPECIFIC__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/helper_macros.hpp#L214)

<a id="operand-571fb1a435eda63"></a> 该预处理段中的具名配置为 `CUDA_ARCH_FAMILY`。原行 `#if defined(__CUDA_ARCH_FAMILY_SPECIFIC__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/helper_macros.hpp#L225)

<a id="operand-38e23cb881c5398"></a> 该预处理段中的具名配置为 `CUDA_ARCH_CONDITIONAL_OR_FAMILY`。原行 `#if !defined(CUDA_ARCH_CONDITIONAL_OR_FAMILY)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/helper_macros.hpp#L233)

<a id="operand-7f4b4d7611fa6f6"></a> 该预处理段中的具名配置为 `CUTLASS_DEBUG_TRACE_LEVEL`。原行 `#ifndef CUTLASS_DEBUG_TRACE_LEVEL` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/trace.h#L42)

<a id="operand-9d4d8111260b315"></a> 该预处理段中的具名配置为 `CUTLASS_TRACE_HOST`。原行 `#if defined(__CUDA_ARCH__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/trace.h#L49)

<a id="operand-a9987eb01799d3e"></a> 该预处理段中的具名配置为 `CUTLASS_DEBUG_TRACE_LEVEL`。原行 `#ifndef CUTLASS_DEBUG_TRACE_LEVEL` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/trace.h#L42)

<a id="operand-5c391b8e1c6d71a"></a> 该预处理段中的具名配置为 `CUTLASS_TRACE_HOST`。原行 `#if defined(__CUDA_ARCH__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/trace.h#L49)

<a id="operand-76d691fe9162117"></a> 该预处理段中的具名配置为 `FLASHINFER_ATTENTION_MASK_CUH_`。原行 `#ifndef FLASHINFER_ATTENTION_MASK_CUH_` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mask.cuh#L16)

<a id="operand-5ffb7d22a546523"></a> 该预处理段中的具名配置为 `FLASHINFER_STATE_CUH_`。原行 `#ifndef FLASHINFER_STATE_CUH_` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/state.cuh#L16)

<a id="operand-e6041b8acbdb9ff"></a> 该预处理段中的具名配置为 `FLASHINFER_ATTENTION_VARIANTS_CUH_`。原行 `#ifndef FLASHINFER_ATTENTION_VARIANTS_CUH_` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/variants.cuh#L16)

<a id="operand-c89633b961be081"></a> 该预处理段中的具名配置为 `FLASHINFER_ATTENTION_IMPL_CUH_`。原行 `#ifndef FLASHINFER_ATTENTION_IMPL_CUH_` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention_impl.cuh#L16)

<a id="operand-96649fb82b56487"></a> 该预处理段中的具名配置为 `FLASHINFER_FASTDIV_CUH_`。原行 `#ifndef FLASHINFER_FASTDIV_CUH_` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/fastdiv.cuh#L16)

<a id="operand-b11d5db664daf64"></a> 该预处理段中的具名配置为 `FLASHINFER_GEMM_BMM_FP8_CUH_, FLASHINFER_CUBLAS_CHECK`。原行 `#ifndef FLASHINFER_GEMM_BMM_FP8_CUH_` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/bmm_fp8.cuh#L16)

<a id="operand-20f102315d3842e"></a> 该预处理段中的具名配置为 `FLASHINFER_GROUP_GEMM_LORA_CUH_`。原行 `#ifndef FLASHINFER_GROUP_GEMM_LORA_CUH_` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_lora.cuh#L16)

<a id="operand-f7ea3ea043e37f2"></a> 该预处理段中的具名配置为 `FLASHINFER_GROUP_GEMV_CUH_`。原行 `#ifndef FLASHINFER_GROUP_GEMV_CUH_` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemv.cuh#L16)

<a id="operand-8b7679b94c0da80"></a> 该预处理段中的具名配置为 `FLASHINFER_GEMM_MM_BF16_CUBLASLT_CUH_`。原行 `#ifndef FLASHINFER_GEMM_MM_BF16_CUBLASLT_CUH_` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mm_bf16_cublaslt.cuh#L16)

<a id="operand-8285ae3912b6bc0"></a> 该预处理段中的具名配置为 `FLASHINFER_LAYOUT_CUH_`。原行 `#ifndef FLASHINFER_LAYOUT_CUH_` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/layout.cuh#L16)

<a id="operand-c94df68ba2f0718"></a> 该预处理段中的具名配置为 `FLASHINFER_MAMBA_CHECKPOINTING_SSU_CUH_`。原行 `#ifndef FLASHINFER_MAMBA_CHECKPOINTING_SSU_CUH_` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/checkpointing_ssu.cuh#L16)

<a id="operand-84d3a20e8f5419d"></a> 该预处理段中的具名配置为 `FLASHINFER_MAMBA_SELECTIVE_STATE_UPDATE_CUH_`。原行 `#ifndef FLASHINFER_MAMBA_SELECTIVE_STATE_UPDATE_CUH_` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/selective_state_update.cuh#L16)

<a id="operand-746bc190cb468f7"></a> 该预处理段中的具名配置为 `FLASHINFER_QUANTIZATION_CUH_`。原行 `#ifndef FLASHINFER_QUANTIZATION_CUH_` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/quantization.cuh#L16)

<a id="operand-126e7fda38f73fc"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/annotated_ptr_base.h#L53)

<a id="operand-aa2ed269c999063"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/annotated_ptr_base.h#L83)

<a id="operand-d167115bc9fccca"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/associate_access_property.h#L57)

<a id="operand-32ea9f9267a2783"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/createpolicy.h#L44)

<a id="operand-eb0cf78057832a9"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_arrive_tx.h#L25)

<a id="operand-01164e1a0f8bf22"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_expect_tx.h#L25)

<a id="operand-83a790386b04a11"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__bit/bitmask.h#L24)

<a id="operand-44ce78eb3a03b7d"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `CLANG` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/sincos.h#L46)

<a id="operand-16fbd1f59443b40"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_id.h#L180)

<a id="operand-6141ee9fac7de68"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L527)

<a id="operand-94eb74addc36234"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/compute_capability.h#L200)

<a id="operand-a05177f2f9af8e2"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__functional/for_each_canceled.h#L24)

<a id="operand-e47869b4bf42a0c"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/cluster_level.h#L48)

<a id="operand-da2686fc9084704"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/thread_level.h#L33)

<a id="operand-6baf7c07b36061c"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/thread_level.h#L52)

<a id="operand-b7d393447fd3271"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/warp_level.h#L47)

[返回PORTABLE 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-48e870b2a)
