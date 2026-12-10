# PORTABLE · 实际启动几何（12）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-23aba354f8884"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_batched.h#L427)

<a id="rule-d4c7c4df04de4"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/device/gemm_batched.h#L428)

<a id="rule-1d12dc4eeac1f"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/device/gemm_blockwise.h#L504)

<a id="rule-2312461963f51"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_complex.h#L448)

<a id="rule-167706d438e8f"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/device/gemm_complex.h#L449)

<a id="rule-11f7d17a0d9ac"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/ell_gemm.h#L521)

<a id="rule-d5cc1d53555b3"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/ell_gemm.h#L521)

<a id="rule-1d7b398854685"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/ell_gemm.h#L521)

<a id="rule-f58b8e214ecbf"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm.h#L495)

<a id="rule-2f3ecd058c07e"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm.h#L495)

<a id="rule-eb8408afe377d"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm.h#L495)

<a id="rule-2c6aeeab8b096"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_array.h#L450)

<a id="rule-02ad7ede82e3a"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_array.h#L450)

<a id="rule-d10afa0139491"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_array.h#L450)

<a id="rule-fd84029d6d17e"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_batched.h#L428)

<a id="rule-a8d160752dd5e"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_batched.h#L428)

<a id="rule-d0d972cd389de"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_batched.h#L428)

<a id="rule-7cae98dc8265f"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_blockwise.h#L504)

<a id="rule-ff5828f809551"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_complex.h#L449)

<a id="rule-cb5f5a7f94a6c"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_complex.h#L449)

<a id="rule-d9892ad003648"></a> `Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_complex.h#L449)

<a id="rule-28e0d07c1df41"></a> `B2bGemm::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/device/b2b_gemm.h#L320)

<a id="rule-7479fbc2addcc"></a> `B2bGemm::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/device/b2b_gemm.h#L320)

<a id="rule-3130de79cd105"></a> `B2bImplicitGemmConvolution::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/device/b2b_implicit_gemm_convolution.h#L266)

<a id="rule-d62509e9d6bf6"></a> `B2bImplicitGemmConvolution::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/device/b2b_implicit_gemm_convolution.h#L266)

<a id="rule-c5977f6c080d4"></a> `B2bImplicitGemmConvolution::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/device/b2b_implicit_gemm_convolution.h#L266)

<a id="rule-be95c574bd5d5"></a> `BaseGrouped::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/device/base_grouped.h#L436)

<a id="rule-1bd7484d512ad"></a> `BaseGrouped::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/base_grouped.h#L435)

<a id="rule-3cc4217982443"></a> `BaseGrouped::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/base_grouped.h#L436)

<a id="rule-ad8f790ff3687"></a> `BaseGrouped::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/base_grouped.h#L436)

<a id="rule-8d14ffa3d03f3"></a> `BaseGrouped::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/base_grouped.h#L436)

<a id="rule-1f60b1744ee5b"></a> `BlockForEach::BlockForEach`。启动 `kernel::BlockForEach`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_foreach.h#L134)

<a id="rule-ce33437197abb"></a> `BlockForEach::BlockForEach`。启动 `kernel::BlockForEach`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_foreach.h#L134)

<a id="rule-ec37af8d10b22"></a> `ConvUniversalAdapter::run`。分支 `条件分支 (ConvKernel::ArchTag::kMinComputeCapability >= 90)，前项的 else 分支，条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/device/conv_universal_adapter.hpp#L387)

<a id="rule-d990da55df51f"></a> `ConvUniversalAdapter::run`。分支 `条件分支 (ConvKernel::ArchTag::kMinComputeCapability >= 90)，前项的 else 分支，条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/device/conv_universal_adapter.hpp#L362)

<a id="rule-31dc8d56a51ac"></a> `ConvUniversalAdapter::run`。分支 `条件分支 (ConvKernel::ArchTag::kMinComputeCapability >= 90)，前项的 else 分支，条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/conv_universal_adapter.hpp#L388)

<a id="rule-3c4f0588cf9f7"></a> `ConvUniversalAdapter::run`。分支 `条件分支 (ConvKernel::ArchTag::kMinComputeCapability >= 90)，前项的 else 分支，条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/device/conv_universal_adapter.hpp#L387)

<a id="rule-c2582bb38577e"></a> `ConvUniversalAdapter::run`。分支 `条件分支 (ConvKernel::ArchTag::kMinComputeCapability >= 90)，前项的 else 分支，条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/device/conv_universal_adapter.hpp#L387)

<a id="rule-1a065153de3b0"></a> `ConvUniversalAdapter::run`。分支 `条件分支 (ConvKernel::ArchTag::kMinComputeCapability >= 90)，条件分支 (kEnableCudaHostAdapter)，前项的 else 分支，条件分支 (ConvKernel::ArchTag::kMinComputeCapability == 90 &#124;&#124; ConvKernel::ArchTag::kMinComputeCapability == 100 )，条件分支 (is_static_1x1x1)`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/device/conv_universal_adapter.hpp#L344)

<a id="rule-c64ba46d2bad6"></a> `ConvUniversalAdapter::run`。分支 `条件分支 (ConvKernel::ArchTag::kMinComputeCapability >= 90)，条件分支 (kEnableCudaHostAdapter)，前项的 else 分支，条件分支 (ConvKernel::ArchTag::kMinComputeCapability == 90 &#124;&#124; ConvKernel::ArchTag::kMinComputeCapability == 100 )，条件分支 (is_static_1x1x1)`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/device/conv_universal_adapter.hpp#L333)

<a id="rule-da2ecee07e6a0"></a> `ConvUniversalAdapter::run`。分支 `条件分支 (ConvKernel::ArchTag::kMinComputeCapability >= 90)，条件分支 (kEnableCudaHostAdapter)，前项的 else 分支，条件分支 (ConvKernel::ArchTag::kMinComputeCapability == 90 &#124;&#124; ConvKernel::ArchTag::kMinComputeCapability == 100 )，条件分支 (is_static_1x1x1)`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/conv_universal_adapter.hpp#L344)

<a id="rule-d304fa7a528cd"></a> `ConvUniversalAdapter::run`。分支 `条件分支 (ConvKernel::ArchTag::kMinComputeCapability >= 90)，条件分支 (kEnableCudaHostAdapter)，前项的 else 分支，条件分支 (ConvKernel::ArchTag::kMinComputeCapability == 90 &#124;&#124; ConvKernel::ArchTag::kMinComputeCapability == 100 )，条件分支 (is_static_1x1x1)`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/device/conv_universal_adapter.hpp#L344)

<a id="rule-63225aaff483e"></a> `ConvUniversalAdapter::run`。分支 `条件分支 (ConvKernel::ArchTag::kMinComputeCapability >= 90)，条件分支 (kEnableCudaHostAdapter)，前项的 else 分支，条件分支 (ConvKernel::ArchTag::kMinComputeCapability == 90 &#124;&#124; ConvKernel::ArchTag::kMinComputeCapability == 100 )，条件分支 (is_static_1x1x1)`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/device/conv_universal_adapter.hpp#L344)

<a id="rule-7f5aa2e35ff0a"></a> `CustomAllreduce::allreduce`。启动 `name`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `blocks, threads, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/vllm_custom_all_reduce.cuh#L473)

<a id="rule-41e7d0c0becf4"></a> `CustomLess`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, threads_in_block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_sort.cu#L77)

<a id="rule-0aaca42c2987b"></a> `DeviceRleDispatch::Invoke`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `device_rle_sweep_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_rle.cuh#L437)

<a id="rule-f7a336e395189"></a> `DeviceRleDispatch::Invoke`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `device_scan_init_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_rle.cuh#L407)

<a id="rule-72a231968f7bb"></a> `DirectConvolution::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/device/direct_convolution.h#L234)

<a id="rule-9ee874c75eae7"></a> `DirectConvolution::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/device/direct_convolution.h#L232)

<a id="rule-1146cf76b701c"></a> `DirectConvolution::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/device/direct_convolution.h#L234)

<a id="rule-2ef1aa61faeff"></a> `DirectConvolution::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/direct_convolution.h#L234)

<a id="rule-d93ab9ac4f567"></a> `DirectConvolution::run`。分支 `条件分支 (params_.ptr_reordered_B != nullptr)`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/device/direct_convolution.h#L215)

<a id="rule-109d9ddbe92cf"></a> `DirectConvolution::run`。分支 `条件分支 (params_.ptr_reordered_B != nullptr)`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/device/direct_convolution.h#L214)

<a id="rule-9cec50c4fd82f"></a> `DirectConvolution::run`。分支 `条件分支 (params_.ptr_reordered_B != nullptr)`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/device/direct_convolution.h#L215)

<a id="rule-b2ade79d2ccfa"></a> `DirectConvolution::run`。分支 `条件分支 (params_.ptr_reordered_B != nullptr)`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/direct_convolution.h#L215)

<a id="rule-131284096eb09"></a> `DispatchBatchMemcpy::Invoke`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `BatchMemcpyKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_batch_memcpy.cuh#L582)

<a id="rule-75d3d6441f3b8"></a> `DispatchBatchMemcpy::Invoke`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `InitTileStateKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_batch_memcpy.cuh#L554)

<a id="rule-9a7eb2491809c"></a> `DispatchBatchMemcpy::Invoke`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `MultiBlockBatchMemcpyKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_batch_memcpy.cuh#L621)

<a id="rule-f7dfcf635cff9"></a> `DispatchRadixSort::InvokePass`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `downsweep_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L491)

<a id="rule-1888646e31375"></a> `DispatchRadixSort::InvokePass`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `scan_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L466)

<a id="rule-a288b4948024f"></a> `DispatchRadixSort::InvokePass`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `upsweep_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L427)

<a id="rule-52251ca0ed942"></a> `DispatchRadixSort::__invoke_onesweep`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `exclusive_sum_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L748)

<a id="rule-eca0116f7fa4e"></a> `DispatchRadixSort::__invoke_onesweep`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `histogram_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L721)

<a id="rule-2212018aae13a"></a> `DispatchRadixSort::__invoke_onesweep`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `onesweep_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L792)

<a id="rule-0fe3fd9ec323f"></a> `DispatchRadixSort::__invoke_single_tile`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `single_tile_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L361)

<a id="rule-31af52356a8a1"></a> `DispatchReduce`。分支 `条件分支 (num_items <= static_cast<OffsetT>(active_policy.single_tile.block_threads * active_policy.single_tile.items_per_thread))，编译分支 CUB_DEBUG_LOG`。启动 `DeviceReduceSingleTileKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce.cuh#L804)

<a id="rule-ae4a5a7ccc601"></a> `DispatchReduce::InvokePasses`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `DeviceReduceKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%lu, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce.cuh#L385)

<a id="rule-a24bab9065d28"></a> `DispatchReduce::InvokePasses`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `DeviceReduceSingleTileKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce.cuh#L412)

<a id="rule-781459b7b9e7b"></a> `DispatchReduce::InvokeSingleTile`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `DeviceReduceSingleTileKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce.cuh#L287)

<a id="rule-cb0adf97ad1c1"></a> `DispatchReduceByKey::Invoke`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `init_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce_by_key.cuh#L425)

<a id="rule-f9f34328f9893"></a> `DispatchReduceByKey::Invoke`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `reduce_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce_by_key.cuh#L473)

<a id="rule-be61cfcb327c0"></a> `DispatchScan::Invoke`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `init_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_scan.cuh#L290)

<a id="rule-af9e834403458"></a> `DispatchScan::Invoke`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `scan_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_scan.cuh#L330)

<a id="rule-d9f1508a691c4"></a> `DispatchScanByKey::Invoke`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `init_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_scan_by_key.cuh#L385)

<a id="rule-b62cb991f1bb2"></a> `DispatchScanByKey::Invoke`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `scan_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_scan_by_key.cuh#L415)

<a id="rule-0fe3c60c81890"></a> `DispatchSegmentedRadixSort::InvokePass`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `segmented_kernels`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%lld, %lld, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_segmented_radix_sort.cuh#L288)

<a id="rule-98c4523c5a1d5"></a> `DispatchSegmentedReduce`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `SegmentedDeviceReduceKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%ld, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_segmented_reduce.cuh#L540)

<a id="rule-869ab450e8082"></a> `DispatchSelectIf::Invoke`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `scan_init_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_select_if.cuh#L654)

<a id="rule-63d27dbbad478"></a> `DispatchStreamingReduceByKey::Invoke`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `init_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_streaming_reduce_by_key.cuh#L236)

<a id="rule-998845d1397ae"></a> `DispatchStreamingReduceByKey::Invoke`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `reduce_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_streaming_reduce_by_key.cuh#L263)

<a id="rule-b79cde0d49698"></a> `DispatchThreeWayPartitionIf::Invoke`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `three_way_partition_init_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_three_way_partition.cuh#L220)

<a id="rule-c6d3d1f20425c"></a> `DispatchThreeWayPartitionIf::Invoke`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `three_way_partition_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_three_way_partition.cuh#L265)

<a id="rule-045e880137e04"></a> `DispatchUniqueByKey::Invoke`。分支 `编译分支 CUB_DEBUG_LOG`。启动 `init_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `%d, %d, 0, %lld`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_unique_by_key.cuh#L304)

<a id="rule-aefffbd258b9b"></a> `DualGemm::Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/device/dual_gemm.h#L467)

<a id="rule-0b1a3a3587e5a"></a> `DualGemm::Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/device/dual_gemm.h#L467)

<a id="rule-7fd306b087153"></a> `EPException`。分支 `编译分支 LAUNCH_KERNEL，编译分支 DISABLE_SM90_FEATURES，前项的 else 分支`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `__num_sms, __num_threads, 0, __stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/macros.cuh#L102)

<a id="rule-0aa5f4825fd5e"></a> `EpiloguePlanarComplexTestbed::run`。启动 `test::kernel::epilogue_planar_complex_threadblock`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/testbed_planar_complex.h#L304)

<a id="rule-cef26a65e784a"></a> `EpiloguePlanarComplexTestbed::run`。启动 `test::kernel::epilogue_planar_complex_threadblock`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/testbed_planar_complex.h#L304)

<a id="rule-c730647a49430"></a> `EpilogueTestbed::run`。启动 `test::kernel::epilogue_threadblock`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/testbed.h#L268)

<a id="rule-c304ea3b27e6b"></a> `EpilogueTestbed::run`。启动 `test::kernel::epilogue_threadblock`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/testbed.h#L268)

<a id="rule-9b627a830ac14"></a> `EpilogueWithReductionTestbed::run`。启动 `test::kernel::epilogue_with_reduction_threadblock`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_testbed.h#L300)

<a id="rule-5786b4d73ea68"></a> `EpilogueWithReductionTestbed::run`。启动 `test::kernel::epilogue_with_reduction_threadblock`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_testbed.h#L300)

<a id="rule-cf3a77da5bdac"></a> `Fp8Gemm::run`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_size, BLOCK_SIZE, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L694)

<a id="rule-0a3fae01acd46"></a> `Fp8Gemm::run`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_size, BLOCK_SIZE, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L723)

<a id="rule-440f801d12e97"></a> `Fp8Gemm::run`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_size, BLOCK_SIZE, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L756)

<a id="rule-a4ccd4ca6d65b"></a> `GemmLayernorm::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `gemm_grid, gemm_block, gemm_smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L1010)

<a id="rule-c62136b11c5b5"></a> `GemmLayernorm::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `gemm_grid, gemm_block, gemm_smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L1010)

<a id="rule-42a28b4053b88"></a> `GemmLayernorm::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `gemm_grid, gemm_block, gemm_smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L1010)

<a id="rule-4e0ed643f0afd"></a> `GemmSoftmax::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `gemm_grid, gemm_block, gemm_smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L593)

<a id="rule-1baa923138bb7"></a> `GemmSoftmax::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `gemm_grid, gemm_block, gemm_smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L593)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
