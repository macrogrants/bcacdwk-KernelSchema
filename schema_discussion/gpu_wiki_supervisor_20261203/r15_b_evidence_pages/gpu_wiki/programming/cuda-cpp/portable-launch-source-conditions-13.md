# PORTABLE · 实际启动几何（13）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9b38d4db776e2"></a> `GemmUniversalAdapter< GemmKernel_, cute::enable_if_t<gemm::detail::IsCutlass3GemmKernel<GemmKernel_>::value>>::run`。分支 `条件分支 (GemmKernel::ArchTag::kMinComputeCapability >= 90)，前项的 else 分支，条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_adapter.h#L405)

<a id="rule-13a68a98d3a2e"></a> `GemmUniversalBase::run`。分支 `条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。启动 `Kernel2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, kSharedStorageSize, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_base.h#L462)

<a id="rule-61b96aa89324f"></a> `GemmUniversalBase::run`。分支 `条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。启动 `Kernel2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, kSharedStorageSize, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_base.h#L439)

<a id="rule-b78f072da44eb"></a> `GemmUniversalBase::run`。分支 `条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。启动 `Kernel2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, kSharedStorageSize, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_base.h#L462)

<a id="rule-a61a7ba6a7d2a"></a> `GemmUniversalBase::run`。分支 `条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。启动 `Kernel2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, kSharedStorageSize, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/device/gemm_universal_base.h#L460)

<a id="rule-859e4df198b19"></a> `GemmUniversalBase::run`。分支 `条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。启动 `Kernel2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, kSharedStorageSize, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_base.h#L460)

<a id="rule-1a813c9e74589"></a> `GemmUniversalBase::run`。分支 `条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。启动 `Kernel2`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, kSharedStorageSize, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_base.h#L461)

<a id="rule-5a7c5ce270dc8"></a> `Gemv::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemv.h#L144)

<a id="rule-1a5aad9b9fee8"></a> `Gemv::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/device/gemv.h#L145)

<a id="rule-52ba4c156c872"></a> `Gemv::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemv.h#L145)

<a id="rule-a670a3e71ecb6"></a> `Gemv::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemv.h#L145)

<a id="rule-3f3807f733d10"></a> `GemvBlockScaled::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/device/gemv_blockscaled.h#L146)

<a id="rule-bb7c2b4bf4acd"></a> `GemvBlockScaled::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemv_blockscaled.h#L146)

<a id="rule-81c96b2f851fe"></a> `GemvBlockScaled::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemv_blockscaled.h#L146)

<a id="rule-bbc8bf94a1f4e"></a> `ImplicitGemmConvolution::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/device/implicit_gemm_convolution.h#L294)

<a id="rule-ab2d610913108"></a> `ImplicitGemmConvolution::run`。分支 `条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/device/implicit_gemm_convolution.h#L348)

<a id="rule-8b88625277f99"></a> `ImplicitGemmConvolution::run`。分支 `条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/implicit_gemm_convolution.h#L348)

<a id="rule-fe259a4852b84"></a> `ImplicitGemmConvolution::run`。分支 `条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/device/implicit_gemm_convolution.h#L348)

<a id="rule-5578996fafafa"></a> `ImplicitGemmConvolutionFusion::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/device/implicit_gemm_convolution_fusion.h#L235)

<a id="rule-fa9458a2bfed6"></a> `ImplicitGemmConvolutionFusion::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/device/implicit_gemm_convolution_fusion.h#L234)

<a id="rule-5212161ec94ce"></a> `ImplicitGemmConvolutionFusion::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/implicit_gemm_convolution_fusion.h#L235)

<a id="rule-761ade9f121a2"></a> `ImplicitGemmConvolutionFusion::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/device/implicit_gemm_convolution_fusion.h#L235)

<a id="rule-f9825b56ab543"></a> `Index`。启动 `test`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/index_operator.pass.cpp#L292)

<a id="rule-123c7a42343fd"></a> `KernelLaunchConfiguration::kernel_launch`。分支 `条件分支 (not launch_with_pdl)`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_dims, block_dims, smem_size, cuda_stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/kernel_launch.h#L91)

<a id="rule-735a68e952d23"></a> `KernelLaunchConfiguration::kernel_launch`。分支 `条件分支 (not launch_with_pdl)`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_dims, block_dims, smem_size, cuda_stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/kernel_launch.h#L91)

<a id="rule-725321ee08630"></a> `KernelLaunchConfiguration::kernel_launch`。分支 `条件分支 (not launch_with_pdl)`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_dims, block_dims, smem_size, cuda_stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/kernel_launch.h#L91)

<a id="rule-dde278c820763"></a> `ProblemVisitorRunner::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_rank_2k_scheduler.h#L328)

<a id="rule-56a5e2890df30"></a> `ProblemVisitorRunner::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_rank_2k_scheduler.h#L328)

<a id="rule-ca720c63e7111"></a> `ProblemVisitorRunner::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_scheduler.h#L286)

<a id="rule-13b2f315c4652"></a> `ProblemVisitorRunner::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_scheduler.h#L286)

<a id="rule-900936c22ec66"></a> `Range`。分支 `编译分支 UNITTESTED_FILE`。启动 `reserved::unit_test_range_func`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/cartesian_iterator.cuh#L310)

<a id="rule-a5ee69fbd2e6d"></a> `Rank2K::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/device/rank_2k.h#L323)

<a id="rule-1cd031c8fef2a"></a> `Rank2K::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/rank_2k.h#L322)

<a id="rule-173555ac30a19"></a> `Rank2K::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/rank_2k.h#L323)

<a id="rule-6ecff67a03dbd"></a> `Rank2K::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/rank_2k.h#L323)

<a id="rule-071c05a85a8fb"></a> `Rank2K::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/rank_2k.h#L323)

<a id="rule-25a230e9c3925"></a> `RankK::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/device/rank_k.h#L300)

<a id="rule-7b551fded0258"></a> `RankK::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/rank_k.h#L299)

<a id="rule-44ef393a4d4bb"></a> `RankK::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/rank_k.h#L300)

<a id="rule-fe72a2d01f7ec"></a> `RankK::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/rank_k.h#L300)

<a id="rule-c3a5e6df501bc"></a> `RankK::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/rank_k.h#L300)

<a id="rule-054728a0818d3"></a> `ReduceSplitK::Arguments::run`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/device/reduce_split_k.h#L189)

<a id="rule-7cf20fc88fea9"></a> `ReduceSplitK::Arguments::run`。分支 `条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/reduction/device/reduce_split_k.h#L198)

<a id="rule-bd53a3b95ad7a"></a> `ReduceSplitK::Arguments::run`。分支 `条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/device/reduce_split_k.h#L198)

<a id="rule-e1f0677c48f31"></a> `ReduceSplitK::Arguments::run`。分支 `条件分支 (kEnableCudaHostAdapter)，前项的 else 分支`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/device/reduce_split_k.h#L198)

<a id="rule-c062cdfb95117"></a> `ReduceSplitKTestbed::run`。启动 `test::reduction::kernel_reduce_splitk`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L165)

<a id="rule-4a545f9d0e2af"></a> `ReduceSplitKTestbed::run`。启动 `test::reduction::kernel_reduce_splitk`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/kernel/reduce_splitk.cu#L165)

<a id="rule-dd2ee3f05bfc2"></a> `S`。分支 `编译分支 !_CCCL_CUDA_COMPILER(CLANG)`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `4, 256`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/configuration.cu#L297)

<a id="rule-207a936f987c2"></a> `SparseGemm::Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_sparse.h#L482)

<a id="rule-5570a1d07f486"></a> `SparseGemm::Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/device/gemm_sparse.h#L483)

<a id="rule-0fd29ea4e3fd5"></a> `SparseGemm::Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_sparse.h#L483)

<a id="rule-d8ca863923e7a"></a> `SparseGemm::Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse.h#L483)

<a id="rule-eb95a85b2e338"></a> `SparseGemmWithAbsmax::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/device/gemm_sparse_with_absmax.h#L328)

<a id="rule-510e7c548496f"></a> `SparseGemmWithAbsmax::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_sparse_with_absmax.h#L328)

<a id="rule-34a2a1af2e7a6"></a> `SparseGemmWithAbsmax::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse_with_absmax.h#L328)

<a id="rule-cbb82f9ac1407"></a> `SparseGemmWithVisitor::Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/device/gemm_sparse_with_visitor.h#L310)

<a id="rule-3714af53024e8"></a> `SparseGemmWithVisitor::Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse_with_visitor.h#L310)

<a id="rule-860a23b0af831"></a> `SparseGemmWithVisitor::Arguments::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_sparse_with_visitor.h#L310)

<a id="rule-1b64287ea6767"></a> `SparseTestbed::run`。启动 `sparse_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1, 1), dim3(32, 1, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/testbed.h#L1470)

<a id="rule-0ad7d3a162ee6"></a> `SparseTestbed::run`。启动 `sparse_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1, 1), dim3(32, 1, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/testbed.h#L1470)

<a id="rule-d454cd031d689"></a> `StridedRange`。分支 `编译分支 UNITTESTED_FILE`。启动 `unit_test_strided_range_func`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `4, 2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/cartesian_iterator.cuh#L516)

<a id="rule-8c77341c797bc"></a> `Symm::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/symm.h#L340)

<a id="rule-3db37ec39639c"></a> `Symm::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/device/symm.h#L341)

<a id="rule-7d063480330e3"></a> `Symm::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/symm.h#L341)

<a id="rule-e5d6339c43283"></a> `Symm::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/symm.h#L341)

<a id="rule-11308edf4b613"></a> `Symm::run`。启动 `cutlass::Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/symm.h#L341)

<a id="rule-3e7cfc7cb4c3f"></a> `TensorDiagonalForEach::TensorDiagonalForEach`。启动 `kernel::TensorDiagonalForEach`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_foreach.h#L95)

<a id="rule-e5e495845461f"></a> `TensorDiagonalForEach::TensorDiagonalForEach`。启动 `kernel::TensorDiagonalForEach`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_foreach.h#L95)

<a id="rule-d35f6d4d68177"></a> `TensorForEach::TensorForEach`。启动 `kernel::TensorForEach`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_foreach.h#L72)

<a id="rule-590a24d63365a"></a> `TensorForEach::TensorForEach`。启动 `kernel::TensorForEach`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_foreach.h#L72)

<a id="rule-55ce7499b50f0"></a> `TensorReductionAffineContiguous::reduce`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_shape, threadblock_shape, shared_mem_bytes, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/reduction/device/tensor_reduce_affine_contiguous.h#L327)

<a id="rule-14abf954f12dd"></a> `TensorReductionAffineContiguous::reduce`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_shape, threadblock_shape, shared_mem_bytes, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/device/tensor_reduce_affine_contiguous.h#L326)

<a id="rule-35f42dc3f3868"></a> `TensorReductionAffineContiguous::reduce`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_shape, threadblock_shape, shared_mem_bytes, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/device/tensor_reduce_affine_contiguous.h#L327)

<a id="rule-4a9b394155e2f"></a> `TensorReductionAffineContiguous::reduce`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_shape, threadblock_shape, shared_mem_bytes, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/device/tensor_reduce_affine_contiguous.h#L327)

<a id="rule-cd8b4ee514f61"></a> `TensorReductionAffineContiguous::reduce`。分支 `条件分支 (workspace_count)`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_final, threadblock_final, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/reduction/device/tensor_reduce_affine_contiguous.h#L339)

<a id="rule-abd108275cfd9"></a> `TensorReductionAffineContiguous::reduce`。分支 `条件分支 (workspace_count)`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_final, threadblock_final, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/device/tensor_reduce_affine_contiguous.h#L338)

<a id="rule-cad5b3598bd22"></a> `TensorReductionAffineContiguous::reduce`。分支 `条件分支 (workspace_count)`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_final, threadblock_final, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/device/tensor_reduce_affine_contiguous.h#L339)

<a id="rule-01a162dc4dbf4"></a> `TensorReductionAffineContiguous::reduce`。分支 `条件分支 (workspace_count)`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_final, threadblock_final, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/device/tensor_reduce_affine_contiguous.h#L339)

<a id="rule-502f514f05511"></a> `TensorReductionAffineStrided::reduce`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_shape, threadblock_shape, shared_mem_bytes, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/device/tensor_reduce_affine_strided.h#L305)

<a id="rule-19fa88ab4a57c"></a> `TensorReductionAffineStrided::reduce`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_shape, threadblock_shape, shared_mem_bytes, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/reduction/device/tensor_reduce_affine_strided.h#L306)

<a id="rule-970726273e24f"></a> `TensorReductionAffineStrided::reduce`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_shape, threadblock_shape, shared_mem_bytes, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/device/tensor_reduce_affine_strided.h#L306)

<a id="rule-ddbf3d990b2f0"></a> `TensorReductionAffineStrided::reduce`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_shape, threadblock_shape, shared_mem_bytes, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/device/tensor_reduce_affine_strided.h#L306)

<a id="rule-ea2963aa9f7d8"></a> `TensorReductionAffineStrided::reduce`。分支 `条件分支 (workspace_count)`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_final, threadblock_final, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/device/tensor_reduce_affine_strided.h#L318)

<a id="rule-0a406df9e36b5"></a> `TensorReductionAffineStrided::reduce`。分支 `条件分支 (workspace_count)`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_final, threadblock_final, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/reduction/device/tensor_reduce_affine_strided.h#L319)

<a id="rule-452695ee3e69c"></a> `TensorReductionAffineStrided::reduce`。分支 `条件分支 (workspace_count)`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_final, threadblock_final, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/device/tensor_reduce_affine_strided.h#L319)

<a id="rule-2ae547ce5a1f9"></a> `TensorReductionAffineStrided::reduce`。分支 `条件分支 (workspace_count)`。启动 `Kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_final, threadblock_final, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/device/tensor_reduce_affine_strided.h#L319)

<a id="rule-e24c8cb2b6ba0"></a> `TestArray::run`。启动 `test::core::test_array_clear`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L126)

<a id="rule-79c78809ecb65"></a> `TestArray::run`。启动 `test::core::test_array_clear`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L126)

<a id="rule-c612f553d1146"></a> `TestArray::run`。启动 `test::core::test_array_sequence`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L184)

<a id="rule-99b9979c63133"></a> `TestArray::run`。启动 `test::core::test_array_sequence`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L184)

<a id="rule-14d1f0eb01cfd"></a> `TestArray::run`。启动 `test::core::test_array_threadid`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L149)

<a id="rule-26a95ebd1e0e5"></a> `TestArray::run`。启动 `test::core::test_array_threadid`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L149)

<a id="rule-0c93a1ce70183"></a> `TestTensorNHWC::run`。启动 `test::layout::test_nhwc_inverse`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor_nhwc.cu#L133)

<a id="rule-4b01accf0f542"></a> `TestTensorNHWC::run`。启动 `test::layout::test_nhwc_inverse`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor_nhwc.cu#L133)

<a id="rule-8eac049d44d6a"></a> `TestTensorNHWC::run`。启动 `test::layout::test_nhwc_inverse`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor_nhwc.cu#L133)

<a id="rule-91f9f7668230b"></a> `Testbed::run`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1, 1), dim3(1, 1, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/testbed.h#L175)

<a id="rule-03f1fa4fbaebc"></a> `Testbed::run`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1, 1), dim3(1, 1, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/testbed.h#L175)

<a id="rule-fb2abfcc0477d"></a> `Testbed::run`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1, 1), dim3(32, 1, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/testbed.h#L312)

<a id="rule-ad32dc0a81b7c"></a> `Testbed::run`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1, 1), dim3(32, 1, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/testbed.h#L312)

<a id="rule-7cedc443157af"></a> `Testbed::run`。启动 `test::gemm::threadblock::kernel_mma`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_testbed.h#L304)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
