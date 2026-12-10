# PORTABLE · 预处理与工具链条件（2）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-b43376f290fa11a"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/cp_async_bulk_shared_global.h#L25)

<a id="operand-bccf1d15f010bcc"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/elect_one.h#L30)

<a id="operand-0578eae1ba0ba52"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L25)

<a id="operand-cafa7f09525c4f9"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_completion.h#L34)

<a id="operand-ae8a6d5e644fa78"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVCC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/align_down.h#L37)

<a id="operand-7aee9fe04e5a2c1"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVCC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/align_up.h#L38)

<a id="operand-bfd286b6e12321c"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/check_address.h#L26)

<a id="operand-f2a8c199f72cc90"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/check_address.h#L35)

<a id="operand-043eade77c484a3"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVCC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/is_aligned.h#L35)

<a id="operand-fdbf5858575e22a"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/ranges_overlap.h#L37)

<a id="operand-c02014466a8bddb"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__numeric/add_overflow.h#L263)

<a id="operand-9a981c3109bce90"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__numeric/add_overflow.h#L276)

<a id="operand-91a00c746c81108"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/ptx_helper_functions.h#L30)

<a id="operand-3b21d55d8c81e2a"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__type_traits/is_vector_type.h#L26)

<a id="operand-3d66685ba9d5bdb"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/lane_mask.h#L24)

<a id="operand-3cfceddfa17dcb0"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/warp_match_all.h#L24)

<a id="operand-2c5b2b7baba2efc"></a> 该预处理段中的具名配置为 `_NV_TARGET_VAL_SM_88, NV_PROVIDES_SM_88, NV_IS_EXACTLY_SM_88`。原行 `#  if !defined(NV_PROVIDES_SM_88)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L124)

<a id="operand-3a54f9062af71bd"></a> 该预处理段中的具名配置为 `NV_HAS_FEATURE_SM_90a`。原行 `#  ifndef NV_HAS_FEATURE_SM_90a` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L145)

<a id="operand-93e926ea0852d60"></a> 该预处理段中的具名配置为 `_NV_TARGET_VAL_SM_100, NV_PROVIDES_SM_100, NV_IS_EXACTLY_SM_100`。原行 `#  ifndef NV_PROVIDES_SM_100` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L155)

<a id="operand-6d4cbc0fe56c260"></a> 该预处理段中的具名配置为 `NV_HAS_FEATURE_SM_100a`。原行 `#  ifndef NV_HAS_FEATURE_SM_100a` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L176)

<a id="operand-1dc01e79a2f82b8"></a> 该预处理段中的具名配置为 `_NV_TARGET_VAL_SM_103, NV_PROVIDES_SM_103, NV_IS_EXACTLY_SM_103`。原行 `#  ifndef NV_PROVIDES_SM_103` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L186)

<a id="operand-007a1aa2948a4ae"></a> 该预处理段中的具名配置为 `NV_HAS_FEATURE_SM_103a`。原行 `#  ifndef NV_HAS_FEATURE_SM_103a` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L207)

<a id="operand-1a6c1c776c46248"></a> 该预处理段中的具名配置为 `_NV_TARGET_VAL_SM_110, NV_PROVIDES_SM_110, NV_IS_EXACTLY_SM_110`。原行 `#  ifndef NV_PROVIDES_SM_110` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L217)

<a id="operand-36f8b9156b40ab8"></a> 该预处理段中的具名配置为 `NV_HAS_FEATURE_SM_110a`。原行 `#  ifndef NV_HAS_FEATURE_SM_110a` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L238)

<a id="operand-11ca2d52dd15c65"></a> 该预处理段中的具名配置为 `_NV_TARGET_VAL_SM_120, NV_PROVIDES_SM_120, NV_IS_EXACTLY_SM_120`。原行 `#  ifndef NV_PROVIDES_SM_120` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L248)

<a id="operand-b554b0b3930db24"></a> 该预处理段中的具名配置为 `NV_HAS_FEATURE_SM_120a`。原行 `#  ifndef NV_HAS_FEATURE_SM_120a` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L269)

<a id="operand-05e81eab30890bd"></a> 该预处理段中的具名配置为 `_NV_TARGET_VAL_SM_121, NV_PROVIDES_SM_121, NV_IS_EXACTLY_SM_121`。原行 `#  if !defined(NV_PROVIDES_SM_121)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L279)

<a id="operand-a04f15880d23319"></a> 该预处理段中的具名配置为 `NV_HAS_FEATURE_SM_121a`。原行 `#  ifndef NV_HAS_FEATURE_SM_121a` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L300)

<a id="operand-621deb2ac4cb1a3"></a> 该预处理段中的具名配置为 `NV_HAS_FEATURE_SM_100f`。原行 `#  ifndef NV_HAS_FEATURE_SM_100f` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L313)

<a id="operand-6d51a42055f0e37"></a> 该预处理段中的具名配置为 `NV_HAS_FEATURE_SM_103f`。原行 `#  ifndef NV_HAS_FEATURE_SM_103f` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L323)

<a id="operand-a565077a81216eb"></a> 该预处理段中的具名配置为 `NV_HAS_FEATURE_SM_110f`。原行 `#  ifndef NV_HAS_FEATURE_SM_110f` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L333)

<a id="operand-990f6038dd9e83b"></a> 该预处理段中的具名配置为 `NV_HAS_FEATURE_SM_120f`。原行 `#  ifndef NV_HAS_FEATURE_SM_120f` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L343)

<a id="operand-b790f19cac4d4ad"></a> 该预处理段中的具名配置为 `NV_HAS_FEATURE_SM_121f`。原行 `#  ifndef NV_HAS_FEATURE_SM_121f` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L353)

<a id="operand-2fca04a65ee73ce"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `CLANG` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/common/testing.cuh#L30)

<a id="operand-aad9fe989658f7d"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/host_device_types.h#L82)

<a id="operand-71f85ba273b19d4"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/placement_new.h#L15)

<a id="operand-71fb8374e90c52f"></a> 该预处理段中的具名配置为 `NCCL_GIN_MAX_PLUGINS`。原行 `#ifndef NCCL_GIN_MAX_PLUGINS` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/net/example/nccl/net.h#L51)

<a id="operand-4a71ec154e2eb62"></a> 该预处理段中的具名配置为 `NCCL_GIN_MAX_CONNECTIONS`。原行 `#if defined(NCCL_OS_WINDOWS)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/core__types.h#L11)

<a id="operand-029991f057e21aa"></a> 该预处理段中的具名配置为 `NVTOOLSEXT_CUDA_V3`。原行 `#ifndef NVTOOLSEXT_CUDA_V3` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvToolsExtCuda.h#L13)

<a id="operand-b5648bd919fe37a"></a> 该预处理段中的具名配置为 `NVTOOLSEXT_CUDART_V3`。原行 `#ifndef NVTOOLSEXT_CUDART_V3` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvToolsExtCudaRt.h#L14)

<a id="operand-02f6548db592bfb"></a> 该预处理段中的具名配置为 `NVTOOLSEXTV3_MEM_CUDART_V1`。原行 `#ifndef NVTOOLSEXTV3_MEM_CUDART_V1` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nvtx3/nvToolsExtMemCudaRt.h#L8)

<a id="operand-af4615709513694"></a> 该预处理段中的具名配置为 `NCCL_PARAM_IF_CONSTEXPR`。原行 `#ifndef NCCL_PARAM_IF_CONSTEXPR` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/param/utils.h#L24)

<a id="operand-ee66b2c831bad9b"></a> 该预处理段中的具名配置为 `NCCL_PARAM_IF_CONSTEXPR`。原行 `#ifndef NCCL_PARAM_IF_CONSTEXPR` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/param/utils.h#L28)

<a id="operand-6a19f46a001c968"></a> 该预处理段中的具名配置为 `NCCL_GIN_MAX_PLUGINS`。原行 `#ifndef NCCL_GIN_MAX_PLUGINS` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/plugin/nccl_gin.h#L20)

<a id="operand-d9304b7931ba773"></a> 该预处理段中的具名配置为 `NCCL_NET_MAX_PLUGINS`。原行 `#ifndef NCCL_NET_MAX_PLUGINS` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/plugin/nccl_net.h#L37)

<a id="operand-b1efdc7d5ece057"></a> 该预处理段中的具名配置为 `SOCKET_NAME_MAXLEN, NCCL_SOCKET_MAGIC`。原行 `#if defined(__CUDA_ARCH__) &#124;&#124; (!defined(NCCL_OS_WINDOWS) && !defined(NCCL_OS_LINUX))` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/socket.h#L27)

<a id="operand-37409f90f6b782e"></a> 该预处理段中的具名配置为 `NVLS_HANDLE_SIZE`。原行 `#if CUDART_VERSION >= 12010` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/transport.h#L72)

<a id="operand-0eca92193c23e6a"></a> 该预处理段中的具名配置为 `NCCL_NVML_FN`。原行 `#if NCCL_NVML_DIRECT` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/nvmlwrap.cc#L21)

<a id="operand-608a95df1236656"></a> 该预处理段中的具名配置为 `CUDA_ROUND_UP`。原行 `#ifndef CUDA_ROUND_UP` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/src/doca_internal.hpp#L51)

<a id="operand-40193ce8c98e1fb"></a> 该预处理段中的具名配置为 `CUDA_ROUND_DOWN`。原行 `#ifndef CUDA_ROUND_DOWN` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/src/doca_internal.hpp#L56)

<a id="operand-4f83770c1c53c21"></a> 该预处理段中的具名配置为 `CUTLASS_TEST_ENABLE_CACHED_RESULTS`。原行 `#ifndef CUTLASS_TEST_ENABLE_CACHED_RESULTS` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L53)

<a id="operand-2d596bc62499864"></a> 该预处理段中的具名配置为 `CUTLASS_TEST_ENABLE_CACHED_RESULTS`。原行 `#ifndef CUTLASS_TEST_ENABLE_CACHED_RESULTS` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L53)

<a id="operand-d714eb6b927650a"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/include/host_device.h#L8)

<a id="operand-5e4ef9af1ae1232"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/allocator/temporary_allocator.h#L30)

<a id="operand-a1657f3e80d3ca0"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/allocator/temporary_allocator.h#L101)

<a id="operand-2f8e467a47d15e9"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/random/detail/normal_distribution_base.h#L136)

<a id="operand-1f12c6eb5c5d095"></a> 本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/random/detail/normal_distribution_base.h#L136)

<a id="operand-4e8e87b7e6b4078"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/adjacent_difference.h#L16)

<a id="operand-909a02481372ce5"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/assign_value.h#L16)

<a id="operand-5eccbbadd79fe06"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy.h#L28)

<a id="operand-484cec6c748f396"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy.h#L111)

<a id="operand-f79144112e2e4d5"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy.h#L168)

<a id="operand-70f0f1cc6b0546c"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy.h#L212)

<a id="operand-cc6302f1e1e3eac"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy_if.h#L16)

<a id="operand-12963809b6513e0"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/count.h#L16)

<a id="operand-43d6f9c1da76aa7"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/equal.h#L16)

<a id="operand-5d3dadf5096a54b"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/extrema.h#L16)

<a id="operand-75240b74ef5bd8d"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/fill.h#L16)

<a id="operand-7cf548b08546fd3"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/find.h#L16)

<a id="operand-7d29514d79099d9"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/for_each.h#L16)

<a id="operand-e769ad686b04d60"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/gather.h#L16)

<a id="operand-a8073fca5e5f557"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/generate.h#L15)

<a id="operand-9bccdefe1068013"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/get_value.h#L16)

<a id="operand-62857b080a38034"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/inner_product.h#L16)

<a id="operand-7654ea163ea5cf3"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/iter_swap.h#L16)

<a id="operand-979b8c1251a03d6"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/merge.h#L15)

<a id="operand-828e2f4b091f444"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/mismatch.h#L16)

<a id="operand-4cabe593fa68a8b"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/parallel_for.h#L16)

<a id="operand-70b9455e4b24fd3"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/partition.h#L16)

<a id="operand-2c366e1a70374f4"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/per_device_resource.h#L16)

<a id="operand-ee6f7476ea4714b"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/remove.h#L16)

<a id="operand-1e5f80ce42f0782"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/replace.h#L16)

<a id="operand-45afc6656d37386"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reverse.h#L16)

<a id="operand-8a66121eb4baaa9"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan.h#L16)

<a id="operand-94879ba199cedcc"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan_by_key.h#L16)

<a id="operand-a5304fd1300cf0a"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scatter.h#L16)

<a id="operand-8db0f5708d0b3a0"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L16)

<a id="operand-ca217385616c623"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/swap_ranges.h#L16)

<a id="operand-7cbbb50d4c0095e"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/tabulate.h#L16)

<a id="operand-fccb62d3f9bbb64"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/transform.h#L16)

<a id="operand-072360b3730506d"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/transform_reduce.h#L16)

<a id="operand-8eb0ac8de6b85b1"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/transform_scan.h#L16)

<a id="operand-56944ddffdeaf52"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/uninitialized_copy.h#L16)

<a id="operand-1cdec9ea53eebda"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/uninitialized_fill.h#L16)

<a id="operand-b35317f2b7ca06e"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/unique.h#L16)

<a id="operand-f8a5aaae446ed80"></a> 本处由 `_CCCL_CUDA_COMPILATION` 的编译环境判定 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/unique_by_key.h#L16)

<a id="operand-4320df5282cf700"></a> 该预处理段中的具名配置为 `CUDA_LOG`。原行 `#if !defined(__CUDA_ARCH__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/debug.h#L50)

<a id="operand-d14132becdda42e"></a> 该预处理段中的具名配置为 `CUDA_PERROR`。原行 `#ifndef CUDA_PERROR` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/debug.h#L103)

<a id="operand-93502219c3e2fda"></a> 该预处理段中的具名配置为 `CUDA_PERROR_EXIT`。原行 `#ifndef CUDA_PERROR_EXIT` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/debug.h#L110)

<a id="operand-b0ba2eadc626ea2"></a> 该预处理段中的具名配置为 `CUDA_LOG`。原行 `#if !defined(__CUDA_ARCH__)` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/debug.h#L50)

<a id="operand-8021020479b3cf2"></a> 该预处理段中的具名配置为 `CUDA_PERROR`。原行 `#ifndef CUDA_PERROR` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/debug.h#L103)

<a id="operand-f12656c642e4d26"></a> 该预处理段中的具名配置为 `CUDA_PERROR_EXIT`。原行 `#ifndef CUDA_PERROR_EXIT` 限定其编译期可见性，运行时实值不在该宏记录中。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/debug.h#L110)

<a id="operand-4c6dc47e9d80550"></a> `::cuda::std::uint32_t bfind`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/bfind.h#L17)

<a id="operand-320f1bdff4ba07d"></a> `::cuda::std::uint32_t bfind`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/bfind.h#L63)

<a id="operand-112ea832a422808"></a> `::cuda::std::uint32_t bfind`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/bfind.h#L109)

<a id="operand-e8cbe0bc44757d3"></a> `::cuda::std::uint32_t bfind`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/bfind.h#L155)

<a id="operand-8cd61d319092967"></a> `::cuda::std::uint32_t bfind_shiftamt`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/bfind.h#L40)

<a id="operand-7a32b180bed4158"></a> `::cuda::std::uint32_t bfind_shiftamt`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/bfind.h#L86)

<a id="operand-f229fac1e86a3c4"></a> `::cuda::std::uint32_t bfind_shiftamt`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/bfind.h#L132)

<a id="operand-ec9a7db610de943"></a> `::cuda::std::uint32_t bfind_shiftamt`。本处由 `_CCCL_CUDA_COMPILER` 对 `NVHPC` 的预处理判断 决定候选分支是否可见。运行时 GPU 特性另看所选目标。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/bfind.h#L178)

[返回PORTABLE 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-48e870b2a)
